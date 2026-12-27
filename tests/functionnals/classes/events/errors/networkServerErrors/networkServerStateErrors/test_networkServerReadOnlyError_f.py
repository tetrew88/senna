"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkServerErrors.networkServerStateErrors.networkServerReadOnlyError import *
from tests.commons.commonTargetEventTests_f import *

class Test_networkServerReadOnlyError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the NetworkServerReadOnlyError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = NetworkServerReadOnlyError
    target = NetworkServerTarget()
