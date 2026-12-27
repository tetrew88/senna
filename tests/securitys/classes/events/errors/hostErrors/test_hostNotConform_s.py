"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.hostNotConform import *
from tests.commons.commonTargetEventTests_s import *

class Test_hostNotConform_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HostNotConform

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HostNotConform
    target = HostTarget()
