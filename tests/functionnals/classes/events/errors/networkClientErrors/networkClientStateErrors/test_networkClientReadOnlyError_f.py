"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkClientErrors.networkClientStateErrors.networkClientReadOnlyError import *
from tests.commons.commonTargetEventTests_f import *

class Test_networkClientReadOnlyError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the NetworkClientReadOnlyError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = NetworkClientReadOnlyError
    target = NetworkClientTarget()
