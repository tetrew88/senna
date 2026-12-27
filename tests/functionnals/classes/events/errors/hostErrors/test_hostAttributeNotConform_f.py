"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.hostAttributeNotConform import *
from tests.commons.commonTargetEventTests_f import *

class Test_hostAttributeNotConform_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HostAttributeNotConform

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HostAttributeNotConform
    target = HostTarget()
