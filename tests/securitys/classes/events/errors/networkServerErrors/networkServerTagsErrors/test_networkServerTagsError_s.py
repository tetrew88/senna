"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkServerErrors.networkServerTagsErrors.networkServerTagsError import *
from tests.commons.commonTargetEventTests_s import *

class Test_networkServerTagsError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the NetworkServerTagsError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = NetworkServerTagsError
    target = NetworkServerTarget()
