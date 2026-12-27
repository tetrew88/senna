"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.hostAccessEvents.hostAccessEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_hostAccessEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HostAccessEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HostAccessEvent
    target = HostTarget()
