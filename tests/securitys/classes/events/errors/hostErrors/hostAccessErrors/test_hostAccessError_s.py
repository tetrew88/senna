"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.hostAccessErrors.hostAccessError import *
from tests.commons.commonTargetEventTests_s import *

class Test_hostAccessError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HostAccessError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HostAccessError
    target = HostTarget()
