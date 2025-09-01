from neo4j import GraphDatabase
from rasa_sdk import Action, Tracker
from rasa_sdk.executor import CollectingDispatcher

class Neo4jHandler:
    def __init__(self):
        uri = "bolt://localhost:7687"
        self.driver = GraphDatabase.driver(uri, auth=("sowmith", "sowmith111"))  # Replace with yours

    def get_car_info(self, model_name):
        query = """
        MATCH (c:Car {name: $model_name})-[:HAS_ENGINE]->(e),
              (c)-[:HAS_TOP_SPEED]->(s)
        RETURN c.name AS name, e.type AS engine, s.value AS speed
        """
        with self.driver.session() as session:
            result = session.run(query, model_name=model_name)
            return result.single()

    def get_bike_info(self, model_name):
        query = """
        MATCH (b:Motorcycle {name: $model_name})-[:HAS_ENGINE]->(e),
              (b)-[:HAS_TOP_SPEED]->(s)
        RETURN b.name AS name, e.type AS engine, s.value AS speed
        """
        with self.driver.session() as session:
            result = session.run(query, model_name=model_name)
            return result.single()

neo4j = Neo4jHandler()

class ActionGetCarDetails(Action):
    def name(self):
        return "action_get_car_details"

    def run(self, dispatcher, tracker, domain):
        model_name = tracker.get_slot("model_name")
        record = neo4j.get_car_info(model_name)

        if record:
            response = f"The {record['name']} has a {record['engine']} engine and a top speed of {record['speed']}."
        else:
            response = "Sorry, I couldn't find details for that car."

        dispatcher.utter_message(text=response)
        return []

class ActionGetBikeDetails(Action):
    def name(self):
        return "action_get_bike_details"

    def run(self, dispatcher, tracker, domain):
        model_name = tracker.get_slot("model_name")
        record = neo4j.get_bike_info(model_name)

        if record:
            response = f"The {record['name']} has a {record['engine']} engine and a top speed of {record['speed']}."
        else:
            response = "Sorry, I couldn't find details for that bike."

        dispatcher.utter_message(text=response)
        return []
