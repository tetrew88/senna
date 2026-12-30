"""extra import"""
import unittest

"""core imports"""
from classes.events.domicileEvents.domicileOperationEvents.domicileOperationEvent import *
from classes.events.domicileEvents.domicileOperationEvents.domicilePlaceAdded import *
from classes.events.domicileEvents.domicileOperationEvents.domicileStatusChanged import *
from classes.homeAutomation.domiciles.places.rooms.room import Room
from tests.commons.commonTargetEventTests_f import *

class Test_domicileOperationEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the DomicileOperationEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = DomicileOperationEvent
    target = DomicileTarget()

    def test_scenario_new_status_of_a_domicile(self):
        domicile = Domicile(domicileName="Maison", domicileStatus="occupied", readOnly=False)
        instance = DomicileStatusChanged(domicileOldValue=domicile.domicileStatus, readOnly=False)

        domicile.domicileStatus = "holiday"
        instance.domicileNewValue = domicile.domicileStatus
        self.assertTrue(instance.set_target_from_instance(domicile))

        # the event tells everything alone, also after a travel in bytes
        copy = DomicileStatusChanged.__init_from_bytes__(instance.to_bytes())
        self.assertEqual(copy.targetDomicileName, "Maison")
        self.assertEqual(copy.targetDomicileStatus, "holiday")
        self.assertEqual(copy.domicileAttributeName, "domicileStatus")
        self.assertEqual(copy.domicileOldValue, "occupied")
        self.assertEqual(copy.domicileNewValue, "holiday")

    def test_scenario_room_added_in_a_domicile(self):
        domicile = Domicile(domicileName="Maison", readOnly=False)
        room = Room(placeName="Salon", placeType="livingRoom")
        self.assertTrue(domicile.add_place(room))

        instance = DomicilePlaceAdded(readOnly=False)
        self.assertTrue(instance.set_target_from_instance(domicile))
        self.assertTrue(instance.set_place_from_instance(room))
        self.assertIs(domicile.get_place(instance.domicilePlaceId), room)
        self.assertIn("Salon", str(instance))
        self.assertIn("livingRoom", str(instance))