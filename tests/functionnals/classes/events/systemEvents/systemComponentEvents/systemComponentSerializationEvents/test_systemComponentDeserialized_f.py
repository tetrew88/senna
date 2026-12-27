"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemComponentSerializationEvents.systemComponentDeserialized import *
from tests.commons.commonTargetEventTests_f import *

class Test_systemComponentDeserialized_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SystemComponentDeserialized

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SystemComponentDeserialized
    target = SystemComponentTarget()
