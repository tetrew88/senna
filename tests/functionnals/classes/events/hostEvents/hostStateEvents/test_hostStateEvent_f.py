"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.hostStateEvents.hostStateEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_hostStateEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HostStateEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HostStateEvent
    target = HostTarget()
