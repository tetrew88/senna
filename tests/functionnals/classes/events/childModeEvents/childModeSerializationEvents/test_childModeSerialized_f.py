"""extra import"""
import unittest

"""core imports"""
from classes.events.childModeEvents.childModeSerializationEvents.childModeSerialized import *
from tests.commons.commonTargetEventTests_f import *

class Test_childModeSerialized_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ChildModeSerialized

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ChildModeSerialized
    target = ChildModeTarget()
