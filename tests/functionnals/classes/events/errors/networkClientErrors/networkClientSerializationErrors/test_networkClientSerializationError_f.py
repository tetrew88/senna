"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkClientErrors.networkClientSerializationErrors.networkClientSerializationError import *
from tests.commons.commonTargetEventTests_f import *

class Test_networkClientSerializationError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the NetworkClientSerializationError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = NetworkClientSerializationError
    target = NetworkClientTarget()
