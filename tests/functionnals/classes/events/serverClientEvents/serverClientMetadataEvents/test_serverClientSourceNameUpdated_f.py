"""extra import"""
import unittest

"""core imports"""
from classes.events.serverClientEvents.serverClientMetadataEvents.serverClientSourceNameUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_serverClientSourceNameUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ServerClientSourceNameUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ServerClientSourceNameUpdated
    target = ServerClientTarget()
