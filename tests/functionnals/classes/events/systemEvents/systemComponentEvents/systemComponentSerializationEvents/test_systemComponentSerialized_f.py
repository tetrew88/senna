"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemComponentSerializationEvents.systemComponentSerialized import *
from tests.commons.commonTargetEventTests_f import *

class Test_systemComponentSerialized_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SystemComponentSerialized

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SystemComponentSerialized
    target = SystemComponentTarget()
