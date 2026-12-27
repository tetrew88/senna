"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemComponentTagsErrors.systemComponentTagsError import *
from tests.commons.commonTargetEventTests_f import *

class Test_systemComponentTagsError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SystemComponentTagsError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SystemComponentTagsError
    target = SystemComponentTarget()
