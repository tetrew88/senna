"""extra import"""
import unittest

"""core imports"""
from classes.events.childModeEvents.childModeSerializationEvents.childModeDeserialized import *
from tests.commons.commonTargetEventTests_f import *

class Test_childModeDeserialized_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ChildModeDeserialized

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ChildModeDeserialized
    target = ChildModeTarget()
