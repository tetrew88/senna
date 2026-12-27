"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.hostStateErrors.hostReadOnlyError import *
from tests.commons.commonTargetEventTests_s import *

class Test_hostReadOnlyError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HostReadOnlyError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HostReadOnlyError
    target = HostTarget()
