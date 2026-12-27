"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.hostStateErrors.hostStateError import *
from tests.commons.commonTargetEventTests_s import *

class Test_hostStateError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HostStateError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HostStateError
    target = HostTarget()
