"""extra import"""
import unittest

"""core imports"""
from classes.events.serverClientEvents.serverClientMetadataEvents.serverClientExtraDataUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_serverClientExtraDataUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ServerClientExtraDataUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ServerClientExtraDataUpdated
    target = ServerClientTarget()
