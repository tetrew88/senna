"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.hostLifeCycleEvents.hostExpired import *
from tests.commons.commonTargetEventTests_f import *

class Test_hostExpired_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HostExpired

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HostExpired
    target = HostTarget()
