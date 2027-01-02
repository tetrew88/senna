"""extra import"""
import unittest

"""core imports"""
from classes.events.childModeEvents.childModeSerializationEvents.childModeDeserialized import *
from tests.commons.commonTargetEventTests_s import *

class Test_childModeDeserialized_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ChildModeDeserialized

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ChildModeDeserialized
    target = ChildModeTarget()
