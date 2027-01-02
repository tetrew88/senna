"""extra import"""
import unittest

"""core imports"""
from classes.events.personAccessEvents.personAccessMetadataEvents.personAccessMetadataEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_personAccessMetadataEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PersonAccessMetadataEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PersonAccessMetadataEvent
    target = PersonAccessTarget()
