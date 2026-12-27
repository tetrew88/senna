"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkServerErrors.networkServerSerializationErrors.networkServerSerializationError import *
from tests.commons.commonTargetEventTests_f import *

class Test_networkServerSerializationError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the NetworkServerSerializationError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = NetworkServerSerializationError
    target = NetworkServerTarget()
