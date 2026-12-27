"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemComponentSerializationEvents.systemComponentSerialized import *
from tests.commons.commonTargetEventTests_s import *

class Test_systemComponentSerialized_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SystemComponentSerialized

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SystemComponentSerialized
    target = SystemComponentTarget()
