"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.operatingSystemErrors.operatingSystemTagsErrors.operatingSystemTagsError import *
from tests.commons.commonTargetEventTests_f import *

class Test_operatingSystemTagsError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the OperatingSystemTagsError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = OperatingSystemTagsError
    target = OperatingSystemTarget()
