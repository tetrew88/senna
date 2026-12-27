"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.hostSerializationEvents.hostDeserialized import *
from tests.commons.commonTargetEventTests_f import *

class Test_hostDeserialized_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HostDeserialized

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HostDeserialized
    target = HostTarget()
