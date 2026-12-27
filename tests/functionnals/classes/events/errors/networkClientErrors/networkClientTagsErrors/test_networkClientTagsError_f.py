"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkClientErrors.networkClientTagsErrors.networkClientTagsError import *
from tests.commons.commonTargetEventTests_f import *

class Test_networkClientTagsError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the NetworkClientTagsError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = NetworkClientTagsError
    target = NetworkClientTarget()
