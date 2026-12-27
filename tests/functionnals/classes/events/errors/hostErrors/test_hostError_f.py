"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.hostError import *
from tests.commons.commonTargetEventTests_f import *

class Test_hostError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HostError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HostError
    target = HostTarget()
