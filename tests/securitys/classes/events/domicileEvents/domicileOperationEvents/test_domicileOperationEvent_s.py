"""extra import"""
import unittest

"""core imports"""
from classes.events.domicileEvents.domicileOperationEvents.domicileOperationEvent import *
from classes.homeAutomation.domiciles.places.rooms.room import Room
from tests.commons.commonTargetEventTests_s import *

class Test_domicileOperationEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the DomicileOperationEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = DomicileOperationEvent
    target = DomicileTarget()

    def test_security_only_the_identity_of_the_place_in_event(self):
        room = Room(placeName="Salon", placeType="livingRoom", description="valeur-secrete", extraData={"token": "jeton-secret"})
        instance = DomicileOperationEvent(readOnly=False)
        self.assertTrue(instance.set_place_from_instance(room))

        for text in [str(instance), str(instance.to_dict())]:
            self.assertNotIn("valeur-secrete", text)
            self.assertNotIn("jeton-secret", text)