"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.hostStateErrors.hostUnlockedError import *
from tests.commons.commonTargetEventTests_f import *

class Test_hostUnlockedError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HostUnlockedError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HostUnlockedError
    target = HostTarget()
