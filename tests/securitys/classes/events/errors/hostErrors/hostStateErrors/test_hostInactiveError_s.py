"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.hostStateErrors.hostInactiveError import *
from tests.commons.commonTargetEventTests_s import *

class Test_hostInactiveError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HostInactiveError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HostInactiveError
    target = HostTarget()
