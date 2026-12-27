"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.hostLifeCycleEvents.hostInitialized import *
from tests.commons.commonTargetEventTests_f import *

class Test_hostInitialized_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HostInitialized

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HostInitialized
    target = HostTarget()
