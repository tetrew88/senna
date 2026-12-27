"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.hostTagsErrors.hostTagsError import *
from tests.commons.commonTargetEventTests_s import *

class Test_hostTagsError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HostTagsError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HostTagsError
    target = HostTarget()
