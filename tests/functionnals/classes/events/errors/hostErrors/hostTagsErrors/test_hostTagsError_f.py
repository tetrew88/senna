"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.hostTagsErrors.hostTagsError import *
from tests.commons.commonTargetEventTests_f import *

class Test_hostTagsError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HostTagsError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HostTagsError
    target = HostTarget()
