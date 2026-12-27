"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.hostSerializationEvents.hostSerialized import *
from tests.commons.commonTargetEventTests_f import *

class Test_hostSerialized_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HostSerialized

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HostSerialized
    target = HostTarget()
