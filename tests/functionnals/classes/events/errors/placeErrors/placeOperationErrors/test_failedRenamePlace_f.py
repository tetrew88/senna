"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.placeOperationErrors.failedRenamePlace import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedRenamePlace_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedRenamePlace

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedRenamePlace
    target = PlaceTarget()