"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemTagsErrors.systemTagsError import *
from tests.commons.commonTargetEventTests_f import *

class Test_systemTagsError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SystemTagsError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SystemTagsError
    target = SystemTarget()
