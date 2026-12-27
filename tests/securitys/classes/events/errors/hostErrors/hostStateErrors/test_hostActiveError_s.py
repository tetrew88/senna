"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.hostStateErrors.hostActiveError import *
from tests.commons.commonTargetEventTests_s import *

class Test_hostActiveError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HostActiveError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HostActiveError
    target = HostTarget()
