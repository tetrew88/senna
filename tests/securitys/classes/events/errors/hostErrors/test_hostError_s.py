"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.hostError import *
from tests.commons.commonTargetEventTests_s import *

class Test_hostError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HostError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HostError
    target = HostTarget()
