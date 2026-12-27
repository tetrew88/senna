"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.hostAccessEvents.hostAccessEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_hostAccessEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HostAccessEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HostAccessEvent
    target = HostTarget()
