"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkServerErrors.networkServerStateErrors.networkServerPriorityError import *
from tests.commons.commonTargetEventTests_f import *

class Test_networkServerPriorityError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the NetworkServerPriorityError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = NetworkServerPriorityError
    target = NetworkServerTarget()
