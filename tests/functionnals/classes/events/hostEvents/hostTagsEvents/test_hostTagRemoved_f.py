"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.hostTagsEvents.hostTagRemoved import *
from tests.commons.commonTargetEventTests_f import *

class Test_hostTagRemoved_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HostTagRemoved

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HostTagRemoved
    target = HostTarget()
