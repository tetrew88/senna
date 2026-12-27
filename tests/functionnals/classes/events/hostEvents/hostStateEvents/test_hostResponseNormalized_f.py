"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.hostStateEvents.hostResponseNormalized import *
from tests.commons.commonTargetEventTests_f import *

class Test_hostResponseNormalized_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HostResponseNormalized

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HostResponseNormalized
    target = HostTarget()