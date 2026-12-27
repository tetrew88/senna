"""extra import"""
import unittest

"""core imports"""
from classes.events.classEvents.classMetadataEvents.classMetadataEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_classMetadataEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ClassMetadataEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ClassMetadataEvent
    target = MainClassTarget()
