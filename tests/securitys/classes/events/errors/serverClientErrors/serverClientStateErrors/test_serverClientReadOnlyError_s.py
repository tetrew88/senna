"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.serverClientErrors.serverClientStateErrors.serverClientReadOnlyError import *
from tests.commons.commonTargetEventTests_s import *

class Test_serverClientReadOnlyError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ServerClientReadOnlyError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ServerClientReadOnlyError
    target = ServerClientTarget()
