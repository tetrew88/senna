"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.placeOperationErrors.failedRenamePlace import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedRenamePlace_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedRenamePlace

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedRenamePlace
    target = PlaceTarget()