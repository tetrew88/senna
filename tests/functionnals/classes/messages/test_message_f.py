"""extra import"""
import unittest
from datetime import timedelta

"""core imports"""
from classes.events.errors.messageErrors.messageOperationErrors.invalidMessageSignature import InvalidMessageSignature
from classes.events.event import Event
from classes.messages.message import *
from classes.tools.networkTools.networkTool import NetworkTool
from tests.commons.testHelpers.testConnections import *

class Test_message_f(ConnectionTests, unittest.TestCase):
    """
        functional testing class of the Message

            heritage:
                ConnectionTests

            test scenarios:
                1. A program sends an event to another program through a real connection
                2. A program sends a request (simple dict), the other program answers
                3. All the events and errors of the core can travel in a message
                4. A mod sends its own event
                5. The recipient refuses a message, then creates the error of the refusal
                6. A message which waited during a cut of the network is signed again before it is sent
    """

    def setUp(self):
        self.registry = ClassRegistry()
        self.secretKey = Message.create_secret_key()

    def travel(self, message: Message):
        """
            method used for send a message through a real connection

                return:
                    Message (message received by the other program)
        """
        sender, receiver = self.open_connections()
        assert NetworkTool.send_data(sender, message.to_bytes()) == True

        return Message.__init_from_bytes__(NetworkTool.receive_data(receiver))

    def test_scenario_event_through_a_connection(self):
        event = Event(event="temperature too high", description="salon été")
        message = Message(messageSender="kitchen", messageRecipient="homeAutomationSystem", readOnly=False)
        assert message.set_content_from_instance(event, self.registry) == True
        assert message.sign(self.secretKey) == True

        received = self.travel(message)
        assert received == message
        assert received.uuid == message.uuid
        assert received.messageSender == "kitchen"
        assert received.check_signature(self.secretKey) == True
        assert received.is_recent() == True

        receivedEvent = received.create_content_instance(ClassRegistry(), Event)
        assert type(receivedEvent) is Event
        assert receivedEvent == event
        assert receivedEvent.uuid == event.uuid

    def test_scenario_request_and_answer(self):
        request = Message(messageSender="homeAutomationSystem", messageRecipient="kitchen", messageSubject="getTemperature", messageContent={"room": "kitchen"}, readOnly=False)
        assert request.sign(self.secretKey) == True

        received = self.travel(request)
        assert received.check_signature(self.secretKey) == True
        assert received.messageSubject == "getTemperature"

        answer = Message(messageSender=received.messageRecipient, messageRecipient=received.messageSender, messageSubject="temperature", messageContent={"room": received.messageContent["room"], "temperature": 19.5}, readOnly=False)
        assert answer.sign(self.secretKey) == True

        receivedAnswer = self.travel(answer)
        assert receivedAnswer.check_signature(self.secretKey) == True
        assert receivedAnswer.messageRecipient == "homeAutomationSystem"
        assert receivedAnswer.messageContent == {"room": "kitchen", "temperature": 19.5}

    def test_scenario_all_the_events_of_the_core(self):
        eventsCount = 0

        for name in self.registry.classesNames:
            eventClass = self.registry.get_class(name)

            if issubclass(eventClass, Event):
                event = eventClass()
                message = Message(readOnly=False)
                assert message.set_content_from_instance(event, self.registry) == True, name

                received = Message.__init_from_bytes__(message.to_bytes()).create_content_instance(self.registry, Event)
                assert type(received) is eventClass, name
                assert received.checksum == event.checksum, name
                eventsCount += 1

        assert eventsCount > 1000

    def test_scenario_event_of_a_mod(self):
        class RainDetected(Event):
            pass

        modRegistry = ClassRegistry(readOnly=False)
        assert modRegistry.register_class(RainDetected) == True

        message = Message(readOnly=False)
        assert message.set_content_from_instance(RainDetected(), modRegistry) == True
        assert message.messageContentName == "RainDetected"
        assert message.sign(self.secretKey) == True

        received = Message.__init_from_bytes__(message.to_bytes())
        assert received.check_signature(self.secretKey) == True
        assert type(received.create_content_instance(modRegistry, Event)) is RainDetected

        # a program without the mod refuses the content
        assert received.create_content_instance(self.registry, Event) is None

    def test_scenario_refused_message(self):
        message = Message(messageSender="unknown", messageContent={"code": "private value"}, readOnly=False)
        assert message.sign(Message.create_secret_key()) == True

        received = Message.__init_from_bytes__(message.to_bytes())
        assert received.check_signature(self.secretKey) == False

        # the message never creates its errors by itself: the program which receives it chooses to do it
        error = InvalidMessageSignature(readOnly=False)
        assert error.set_target_from_message(received) == True
        assert error.targetClassUuid == message.uuid
        assert error.targetMessageSender == "unknown"
        assert error.eventCode == 403
        assert "private value" not in error.to_json()
        assert message.messageSignature not in error.to_json()

    def test_scenario_message_signed_again(self):
        message = Message(messageSender="kitchen", readOnly=False)
        assert message.sign(self.secretKey) == True
        uuid = message.uuid

        # cut of the network: 10 minutes later, the message is too old
        message._messageDatetime = message.messageDatetime - timedelta(minutes=10)
        assert message.is_recent() == False

        assert message.unlock() == True
        assert message.sign(self.secretKey) == True
        received = Message.__init_from_bytes__(message.to_bytes())
        assert received.is_recent() == True
        assert received.check_signature(self.secretKey) == True

        # same uuid: the recipient knows that it is the same message
        assert received.uuid == uuid
