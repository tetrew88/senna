"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.hostNotConform import *
from tests.commons.commonTargetEventTests_f import *

class Test_hostNotConform_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HostNotConform

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HostNotConform
    target = HostTarget()
