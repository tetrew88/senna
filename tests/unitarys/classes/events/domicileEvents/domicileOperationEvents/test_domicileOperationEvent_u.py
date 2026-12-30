"""extra import"""
import unittest

"""core imports"""
from classes.events.domicileEvents.domicileOperationEvents.domicileOperationEvent import *
from classes.homeAutomation.domiciles.places.exteriors.exterior import Exterior
from classes.homeAutomation.domiciles.places.rooms.room import Room
from tests.commons.commonTargetEventTests_u import *

class Test_domicileOperationEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the DomicileOperationEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = DomicileOperationEvent
    target = DomicileTarget()
    mothers = (DomicileEvent,)
    defaultValues = {
        "domicileAction": "",
        "domicileAttributeName": "",
        "domicileOldValue": "",
        "domicileNewValue": "",
        "domicilePlaceId": "",
        "domicilePlaceName": "",
        "domicilePlaceType": "",
        "eventType": "domicileOperationEvent",
        "event": "domicile operation event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of domicile operation event",
        "classDescription": "class contained all basic information/functinality of all domicile operation event of the core"
    }

    def test_set_place_from_instance(self):
        # a room and an exterior are places: both are accepted
        for place in [Room(placeName="Salon", placeType="livingRoom"), Exterior(placeName="Jardin", placeType="garden")]:
            instance = DomicileOperationEvent(readOnly=False)
            self.assertTrue(instance.set_place_from_instance(place))
            self.assertEqual(instance.domicilePlaceId, place.placeId)
            self.assertEqual(instance.domicilePlaceName, place.placeName)
            self.assertEqual(instance.domicilePlaceType, place.placeType)

    def test_set_place_from_instance_refusals(self):
        corruptedPlace = Room(placeName="Salon")
        corruptedPlace._placeName = 666

        instance = DomicileOperationEvent(readOnly=False)
        for value in ["not_an_instance", None, Domicile(domicileName="Maison"), corruptedPlace]:
            self.assertFalse(instance.set_place_from_instance(value))
            self.assertEqual(instance.domicilePlaceId, "")

        lockedInstance = DomicileOperationEvent()
        self.assertFalse(lockedInstance.set_place_from_instance(Room(placeName="Salon")))
        self.assertEqual(lockedInstance.domicilePlaceName, "")