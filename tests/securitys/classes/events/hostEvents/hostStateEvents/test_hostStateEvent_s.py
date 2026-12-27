"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.hostStateEvents.hostStateEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_hostStateEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HostStateEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HostStateEvent
    target = HostTarget()
