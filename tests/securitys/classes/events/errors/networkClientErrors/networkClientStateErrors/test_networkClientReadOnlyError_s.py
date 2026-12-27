"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkClientErrors.networkClientStateErrors.networkClientReadOnlyError import *
from tests.commons.commonTargetEventTests_s import *

class Test_networkClientReadOnlyError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the NetworkClientReadOnlyError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = NetworkClientReadOnlyError
    target = NetworkClientTarget()
