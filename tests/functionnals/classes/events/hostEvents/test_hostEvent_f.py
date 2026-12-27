"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.hostEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_hostEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HostEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HostEvent
    target = HostTarget()
