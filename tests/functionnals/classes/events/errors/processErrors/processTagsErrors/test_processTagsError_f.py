"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.processTagsErrors.processTagsError import *
from tests.commons.commonTargetEventTests_f import *

class Test_processTagsError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProcessTagsError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProcessTagsError
    target = ProcessTarget()
