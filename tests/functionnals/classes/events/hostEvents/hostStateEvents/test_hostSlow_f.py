"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.hostStateEvents.hostSlow import *
from tests.commons.commonTargetEventTests_f import *

class Test_hostSlow_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HostSlow

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HostSlow
    target = HostTarget()