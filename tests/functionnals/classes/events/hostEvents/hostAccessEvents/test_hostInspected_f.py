"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.hostAccessEvents.hostInspected import *
from tests.commons.commonTargetEventTests_f import *

class Test_hostInspected_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HostInspected

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HostInspected
    target = HostTarget()
