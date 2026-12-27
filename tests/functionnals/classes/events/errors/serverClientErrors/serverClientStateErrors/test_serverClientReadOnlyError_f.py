"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.serverClientErrors.serverClientStateErrors.serverClientReadOnlyError import *
from tests.commons.commonTargetEventTests_f import *

class Test_serverClientReadOnlyError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ServerClientReadOnlyError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ServerClientReadOnlyError
    target = ServerClientTarget()
