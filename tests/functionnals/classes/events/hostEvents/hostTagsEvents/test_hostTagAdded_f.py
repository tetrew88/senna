"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.hostTagsEvents.hostTagAdded import *
from tests.commons.commonTargetEventTests_f import *

class Test_hostTagAdded_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HostTagAdded

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HostTagAdded
    target = HostTarget()
