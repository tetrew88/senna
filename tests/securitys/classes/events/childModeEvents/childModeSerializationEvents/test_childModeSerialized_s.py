"""extra import"""
import unittest

"""core imports"""
from classes.events.childModeEvents.childModeSerializationEvents.childModeSerialized import *
from tests.commons.commonTargetEventTests_s import *

class Test_childModeSerialized_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ChildModeSerialized

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ChildModeSerialized
    target = ChildModeTarget()
