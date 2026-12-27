"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkServerErrors.networkServerTagsErrors.networkServerTagsError import *
from tests.commons.commonTargetEventTests_f import *

class Test_networkServerTagsError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the NetworkServerTagsError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = NetworkServerTagsError
    target = NetworkServerTarget()
