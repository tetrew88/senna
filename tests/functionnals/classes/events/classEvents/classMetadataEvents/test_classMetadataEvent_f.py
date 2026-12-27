"""extra import"""
import unittest

"""core imports"""
from classes.events.classEvents.classMetadataEvents.classMetadataEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_classMetadataEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ClassMetadataEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ClassMetadataEvent
    target = MainClassTarget()
