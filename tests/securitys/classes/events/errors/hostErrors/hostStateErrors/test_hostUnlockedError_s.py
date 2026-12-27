"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.hostStateErrors.hostUnlockedError import *
from tests.commons.commonTargetEventTests_s import *

class Test_hostUnlockedError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HostUnlockedError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HostUnlockedError
    target = HostTarget()
