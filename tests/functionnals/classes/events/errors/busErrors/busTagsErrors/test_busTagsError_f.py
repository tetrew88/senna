"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.busErrors.busTagsErrors.busTagsError import *
from tests.commons.commonTargetEventTests_f import *

class Test_busTagsError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BusTagsError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BusTagsError
    target = BusTarget()
