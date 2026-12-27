"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.hostStateEvents.hostDisabled import *
from tests.commons.commonTargetEventTests_f import *

class Test_hostDisabled_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HostDisabled

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HostDisabled
    target = HostTarget()
