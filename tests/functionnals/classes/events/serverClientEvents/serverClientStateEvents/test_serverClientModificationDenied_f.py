"""extra import"""
import unittest

"""core imports"""
from classes.events.serverClientEvents.serverClientStateEvents.serverClientModificationDenied import *
from tests.commons.commonTargetEventTests_f import *

class Test_serverClientModificationDenied_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ServerClientModificationDenied

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ServerClientModificationDenied
    target = ServerClientTarget()
