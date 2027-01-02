"""extra import"""
import unittest

"""core imports"""
from classes.events.personEvents.personMetadataEvents.personMetadataEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_personMetadataEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PersonMetadataEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PersonMetadataEvent
    target = PersonTarget()
