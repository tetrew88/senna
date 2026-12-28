"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.externalProcessEvents.externalProcessLifeCycleEvents.externalProcessRefreshed import *
from tests.commons.commonTargetEventTests_s import *

class Test_externalProcessRefreshed_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ExternalProcessRefreshed

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ExternalProcessRefreshed
    target = ExternalProcessTarget()
