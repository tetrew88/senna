"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.hostLifeCycleEvents.hostCloned import *
from tests.commons.commonTargetEventTests_f import *

class Test_hostCloned_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HostCloned

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HostCloned
    target = HostTarget()
