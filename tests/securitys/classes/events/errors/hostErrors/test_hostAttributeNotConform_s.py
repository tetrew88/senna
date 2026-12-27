"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.hostAttributeNotConform import *
from tests.commons.commonTargetEventTests_s import *

class Test_hostAttributeNotConform_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HostAttributeNotConform

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HostAttributeNotConform
    target = HostTarget()
