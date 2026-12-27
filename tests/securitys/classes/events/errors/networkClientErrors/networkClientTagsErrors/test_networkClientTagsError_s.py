"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkClientErrors.networkClientTagsErrors.networkClientTagsError import *
from tests.commons.commonTargetEventTests_s import *

class Test_networkClientTagsError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the NetworkClientTagsError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = NetworkClientTagsError
    target = NetworkClientTarget()
